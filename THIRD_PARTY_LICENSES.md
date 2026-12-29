# Third-Party Licenses

The source code of this project is distributed under the MIT License (see [LICENSE](LICENSE)).
This project also contains data from other sources. The MIT License of this project does not apply to that data. It is
listed here together with its license.

## JSPLib (CC BY-SA 4.0)

- **Author:** Diego Olivier Fernandez Pons and the contributors of JSPLib
- **Source:** https://jsplib.org, https://github.com/ScheduleOpt/benchmarks (retrieved on 2026-12-29)
- **License:** [Creative Commons Attribution-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-sa/4.0/)

The following material is based on JSPLib and is available under CC BY-SA 4.0:

- the bounds in `resources/jps_instance_details/bounds.json`. The makespans in `src/jsp_instance_utils/instances` (except
  for the `gen` instances) and the bounds on the instance pages of the documentation are taken from this file. Bounds in
  the instance tables are marked with `JSPLIB`, if they are taken from JSPLib.
- the solutions listed below, in `resources/jsp_instances_solutions/<family>/<instance>` and
  `src/jsp_instance_utils/solutions/<family>/<instance>.py`

**Changes:** The names of the instances were adapted to this project. The bounds were reduced to the lower and the upper
bound. The solutions were converted from sequences of operations to start times, dataframes and sequences of jobs.

|Submission|Solutions|
|:---|:---|
|DECVOR2026|`swv07`|
|DOFP2026|`lta43`, `lta44`, `lta47`, `lta48`, `lta51`, `lta55`, `lta56`, `lta57`, `lta60`, `lta81`, `lta82`, `lta83`, `lta84`, `lta85`, `lta86`, `lta87`, `lta88`, `lta89`, `lta90`|
|XZC2026|`dmu73`, `ko10`, `lta41`, `lta42`, `lta45`, `lta46`, `lta49`, `lta50`, `ta49`|

## SchedulingLab/jsp-instances (MIT)

- **Source:** https://github.com/SchedulingLab/jsp-instances
- **License:** MIT License, see below

The `gen`, `ko`, `lta` and `mt` instances and the files in `resources/jps_instance_details/scheduling_lab` are taken from this
repository.

```text
MIT License

Copyright (c) 2022 SchedulingLab

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## jsspInstancesAndResults (GPL-3.0)

- **Author:** Thomas Weise
- **Source:** https://github.com/thomasWeise/jsspInstancesAndResults
- **License:** [GNU General Public License v3.0](https://www.gnu.org/licenses/gpl-3.0.html)

The section "Instance Information and Statistics" of the README and the page "Table of Instances" of the documentation are based
on the README of this repository. Bounds were updated and the `ko`, `lta` and `mt` instances were added.

## Job Shop Instances and Solutions (no license stated)

- **Author:** Jelke J. van Hoorn
- **Source:** http://jobshop.jjvh.nl

The `abz`, `dmu`, `ft`, `la`, `orb`, `swv`, `ta` and `yn` instances and the bounds in
`resources/jps_instance_details/benchmark_details.json` are taken from this website. The original publications of the instances
are listed in the README.
