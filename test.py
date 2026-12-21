from report import velocity
from radar import duration
assert duration('PT2M15S')==135 and duration('PT1H')==3600
assert velocity([[0,500]],1) is None
assert velocity([[0,500],[3600,570]],1)==[70,1]
assert velocity([[0,500],[3600,570]],24) is None
assert velocity([[0,500],[3600,570],[86400,800]],24)==[300,24]
assert velocity([[0,100],[259200,95]],72)==[-5,72]
print('OK: intervals, missing baseline, count corrections')
