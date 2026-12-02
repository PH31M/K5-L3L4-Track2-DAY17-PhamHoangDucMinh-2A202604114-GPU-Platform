"""Section 2 · autoscaling policies.  YOU EDIT THIS FILE (policy_queue).

A policy is called every DECIDE_EVERY seconds with an observation and a dict it may use
as memory. It returns the number of workers it wants (the controller clamps to [MIN, MAX]).

    Obs fields:
      t            seconds since start
      waiting      tasks in the queue, not started
      running      tasks being served right now
      ready        workers that finished cold start and take work
      starting     workers still in cold start (they cost money, serve nothing)
      cpu          mean CPU utilisation of ready workers, 0..1
      cold_s       cold start of one worker, seconds (from your Section 1 result)
      capacity     tasks/s one ready worker can serve
"""
from __future__ import annotations

import math
from dataclasses import dataclass

MIN_WORKERS, MAX_WORKERS = 1, 16
DECIDE_EVERY = 5


@dataclass
class Obs:
    t: float
    waiting: int
    running: int
    ready: int
    starting: int
    cpu: float
    cold_s: float
    capacity: float


def policy_cpu(obs: Obs, mem: dict) -> int:
    """Baseline, shaped like the Kubernetes HPA: desired = ceil(current * metric / target),
    tolerance 10 %, scale-down only after the recommendation has stayed lower for 30 s."""
    target, tol, window = 0.60, 0.10, 30
    current = obs.ready + obs.starting
    ratio = obs.cpu / target
    desired = current if abs(ratio - 1) <= tol else math.ceil(current * ratio)
    hist = mem.setdefault("recs", [])
    hist.append((obs.t, desired))
    mem["recs"] = hist = [(t, d) for t, d in hist if obs.t - t <= window]
    if desired < current:
        desired = max(d for _, d in hist)
    return desired


def policy_queue(obs: Obs, mem: dict) -> int:
    """TODO (section 2, stage 6): scale on the work that is waiting, not on CPU.

    Things a good answer thinks about (no formula given on purpose):
      * how much work one worker clears per decision interval
      * workers that are still starting will help soon, but not now
      * a burst that lasts less than one cold start
      * scaling down too eagerly, then paying the cold start again
    """
    D = DECIDE_EVERY
    have = obs.ready + obs.starting

    # Arrival rate over the last interval: what was served now plus how fast the queue grew.
    prev = mem.get("waiting", 0)
    mem["waiting"] = obs.waiting
    rate = max(0.0, obs.running + (obs.waiting - prev) / D)

    # A new worker only serves after cold start. Until then the shortfall of the ready workers
    # keeps adding to the queue, so count that future backlog too (looking at most 2 intervals
    # ahead, so a 40 s cold start does not overreact to a short burst).
    shortfall = max(0.0, rate - obs.ready * obs.capacity)
    backlog = obs.waiting + shortfall * min(obs.cold_s, 2 * D)

    # Enough workers to keep up with arrivals and to clear the backlog within ~3 s,
    # close to the 2 s wait SLO. Starting workers are already part of `have`.
    drain_s = 0.6 * D
    need = max(MIN_WORKERS, math.ceil(rate / obs.capacity + backlog / (obs.capacity * drain_s)))

    if need >= have:
        mem["calm_since"] = None
        return need

    # Scale down slowly: only after the queue has stayed empty for one cold start (at least two
    # intervals), and one worker at a time, so a short lull does not cost another cold start.
    if obs.waiting > 0:
        mem["calm_since"] = None
        return have
    if mem.get("calm_since") is None:
        mem["calm_since"] = obs.t
    if obs.t - mem["calm_since"] >= max(2 * D, obs.cold_s):
        mem["calm_since"] = obs.t
        return have - 1
    return have

POLICIES = {"cpu": policy_cpu, "queue": policy_queue}
