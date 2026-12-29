# Solutions

This folder contains the best available solutions of the instances. All solutions were checked with
`jsp_instance_utils.solution_loader.evaluate_solution`. There is one folder per instance with these files:

- `<name>_solution.txt`: the order of the jobs on the machines. The i-th line contains the processing order of the jobs on
  the i-th machine. Jobs and machines are indexed starting from 0. If a job visits a machine several times, it is listed
  several times. The line of a machine without operations is empty. This is the format of the solutions of
  [Optimizizer](https://optimizizer.com). Starting each operation as early as possible yields the makespan.
- `<name>_solution.py`: the solution as pandas dataframe with the start and finish times. Running the file plots the gantt
  chart in the console. This file is missing for instances with more than 50,000 operations because of its size.

|Instance|Makespan|Best known makespan|Source|
|:---|---:|---:|:---|
|abz5|1234|1234|computed with OR-Tools (CP-SAT)|
|abz6|943|943|computed with OR-Tools (CP-SAT)|
|dmu73|6121|6121|JSPLib, https://jsplib.org, submission XZC2026 (issue 35)|
|ft06|55|55|computed with OR-Tools (CP-SAT)|
|ft10|930|930|computed with OR-Tools (CP-SAT)|
|ft20|1165|1165|computed with OR-Tools (CP-SAT)|
|ko10|600000|600000|JSPLib, https://jsplib.org, submission XZC2026 (issue 35)|
|la01|666|666|computed with OR-Tools (CP-SAT)|
|la02|655|655|computed with OR-Tools (CP-SAT)|
|la03|597|597|computed with OR-Tools (CP-SAT)|
|la04|590|590|computed with OR-Tools (CP-SAT)|
|la05|593|593|computed with OR-Tools (CP-SAT)|
|la06|926|926|computed with OR-Tools (CP-SAT)|
|la07|890|890|computed with OR-Tools (CP-SAT)|
|la08|863|863|computed with OR-Tools (CP-SAT)|
|la09|951|951|computed with OR-Tools (CP-SAT)|
|la10|958|958|computed with OR-Tools (CP-SAT)|
|la11|1222|1222|computed with OR-Tools (CP-SAT)|
|la12|1039|1039|computed with OR-Tools (CP-SAT)|
|la13|1150|1150|computed with OR-Tools (CP-SAT)|
|la14|1292|1292|computed with OR-Tools (CP-SAT)|
|la15|1207|1207|computed with OR-Tools (CP-SAT)|
|la16|945|945|computed with OR-Tools (CP-SAT)|
|la17|784|784|computed with OR-Tools (CP-SAT)|
|la18|848|848|computed with OR-Tools (CP-SAT)|
|la19|842|842|computed with OR-Tools (CP-SAT)|
|la20|902|902|computed with OR-Tools (CP-SAT)|
|la21|1046|1046|computed with OR-Tools (CP-SAT)|
|la22|927|927|computed with OR-Tools (CP-SAT)|
|la23|1032|1032|computed with OR-Tools (CP-SAT)|
|la24|935|935|computed with OR-Tools (CP-SAT)|
|la25|977|977|computed with OR-Tools (CP-SAT)|
|la26|1218|1218|computed with OR-Tools (CP-SAT)|
|la27|1235|1235|computed with OR-Tools (CP-SAT)|
|la28|1216|1216|computed with OR-Tools (CP-SAT)|
|la29|1163|1152|computed with OR-Tools (CP-SAT)|
|la30|1355|1355|computed with OR-Tools (CP-SAT)|
|la31|1784|1784|computed with OR-Tools (CP-SAT)|
|la32|1850|1850|computed with OR-Tools (CP-SAT)|
|la33|1719|1719|computed with OR-Tools (CP-SAT)|
|la34|1721|1721|computed with OR-Tools (CP-SAT)|
|la35|1888|1888|computed with OR-Tools (CP-SAT)|
|la36|1268|1268|computed with OR-Tools (CP-SAT)|
|la37|1397|1397|computed with OR-Tools (CP-SAT)|
|la38|1196|1196|computed with OR-Tools (CP-SAT)|
|la39|1233|1233|computed with OR-Tools (CP-SAT)|
|la40|1222|1222|computed with OR-Tools (CP-SAT)|
|lta01|8219|8219|computed with OR-Tools (CP-SAT)|
|lta02|7416|7416|computed with OR-Tools (CP-SAT)|
|lta03|8094|8094|computed with OR-Tools (CP-SAT)|
|lta04|8657|8657|computed with OR-Tools (CP-SAT)|
|lta05|7936|7936|computed with OR-Tools (CP-SAT)|
|lta06|8509|8509|computed with OR-Tools (CP-SAT)|
|lta07|8299|8299|computed with OR-Tools (CP-SAT)|
|lta08|7788|7788|computed with OR-Tools (CP-SAT)|
|lta09|8300|8300|computed with OR-Tools (CP-SAT)|
|lta10|8481|8481|computed with OR-Tools (CP-SAT)|
|lta11|56609|56609|computed with OR-Tools (CP-SAT)|
|lta12|52330|52330|computed with OR-Tools (CP-SAT)|
|lta13|56412|56412|computed with OR-Tools (CP-SAT)|
|lta14|54889|54889|computed with OR-Tools (CP-SAT)|
|lta15|54603|54603|computed with OR-Tools (CP-SAT)|
|lta16|53723|53723|computed with OR-Tools (CP-SAT)|
|lta17|55456|55456|computed with OR-Tools (CP-SAT)|
|lta18|56466|56466|computed with OR-Tools (CP-SAT)|
|lta19|55096|55096|computed with OR-Tools (CP-SAT)|
|lta20|56661|56661|computed with OR-Tools (CP-SAT)|
|lta21|515370|515370|computed with OR-Tools (CP-SAT)|
|lta22|513525|513525|computed with OR-Tools (CP-SAT)|
|lta23|508161|508161|computed with OR-Tools (CP-SAT)|
|lta24|513814|513814|computed with OR-Tools (CP-SAT)|
|lta25|517020|517020|computed with OR-Tools (CP-SAT)|
|lta26|517777|517777|computed with OR-Tools (CP-SAT)|
|lta27|514921|514921|computed with OR-Tools (CP-SAT)|
|lta28|522277|522277|computed with OR-Tools (CP-SAT)|
|lta29|511213|511213|computed with OR-Tools (CP-SAT)|
|lta30|509855|509855|computed with OR-Tools (CP-SAT)|
|lta31|54951|54951|computed with OR-Tools (CP-SAT)|
|lta32|57160|57160|computed with OR-Tools (CP-SAT)|
|lta33|54166|54166|computed with OR-Tools (CP-SAT)|
|lta34|54371|54371|computed with OR-Tools (CP-SAT)|
|lta35|56142|56142|computed with OR-Tools (CP-SAT)|
|lta36|52447|52447|computed with OR-Tools (CP-SAT)|
|lta37|54051|54051|computed with OR-Tools (CP-SAT)|
|lta38|55624|55624|computed with OR-Tools (CP-SAT)|
|lta39|54210|54210|computed with OR-Tools (CP-SAT)|
|lta40|55464|55464|computed with OR-Tools (CP-SAT)|
|lta41|75452|75452|JSPLib, https://jsplib.org, submission XZC2026 (issue 35)|
|lta42|75046|75046|JSPLib, https://jsplib.org, submission XZC2026 (issue 35)|
|lta43|74756|74756|JSPLib, https://jsplib.org, submission DOFP2026 (issue 53)|
|lta44|76284|76284|JSPLib, https://jsplib.org, submission DOFP2026 (issue 53)|
|lta45|75852|75852|JSPLib, https://jsplib.org, submission XZC2026 (issue 35)|
|lta46|75771|75771|JSPLib, https://jsplib.org, submission XZC2026 (issue 35)|
|lta47|75572|75572|JSPLib, https://jsplib.org, submission DOFP2026 (issue 53)|
|lta48|75884|75884|JSPLib, https://jsplib.org, submission DOFP2026 (issue 53)|
|lta49|76755|76755|JSPLib, https://jsplib.org, submission XZC2026 (issue 35)|
|lta50|75391|75391|JSPLib, https://jsplib.org, submission XZC2026 (issue 35)|
|lta51|524102|524102|JSPLib, https://jsplib.org, submission DOFP2026 (issue 54)|
|lta55|523695|523695|JSPLib, https://jsplib.org, submission DOFP2026 (issue 54)|
|lta56|523416|523416|JSPLib, https://jsplib.org, submission DOFP2026 (issue 54)|
|lta57|524619|524619|JSPLib, https://jsplib.org, submission DOFP2026 (issue 54)|
|lta60|524065|524065|JSPLib, https://jsplib.org, submission DOFP2026 (issue 54)|
|lta61|515334|515334|computed with OR-Tools (CP-SAT)|
|lta62|509226|509226|computed with OR-Tools (CP-SAT)|
|lta63|517493|517493|computed with OR-Tools (CP-SAT)|
|lta64|519369|519369|computed with OR-Tools (CP-SAT)|
|lta65|513881|513881|computed with OR-Tools (CP-SAT)|
|lta66|511932|511932|computed with OR-Tools (CP-SAT)|
|lta67|523900|523900|computed with OR-Tools (CP-SAT)|
|lta68|513101|513101|computed with OR-Tools (CP-SAT)|
|lta69|508701|508701|computed with OR-Tools (CP-SAT)|
|lta70|521360|521360|computed with OR-Tools (CP-SAT)|
|lta81|763533|763533|JSPLib, https://jsplib.org, submission DOFP2026 (issue 52)|
|lta82|762299|762299|JSPLib, https://jsplib.org, submission DOFP2026 (issue 52)|
|lta83|763849|763849|JSPLib, https://jsplib.org, submission DOFP2026 (issue 52)|
|lta84|762343|762343|JSPLib, https://jsplib.org, submission DOFP2026 (issue 52)|
|lta85|763184|763184|JSPLib, https://jsplib.org, submission DOFP2026 (issue 52)|
|lta86|762309|762309|JSPLib, https://jsplib.org, submission DOFP2026 (issue 52)|
|lta87|762367|762367|JSPLib, https://jsplib.org, submission DOFP2026 (issue 52)|
|lta88|763555|763555|JSPLib, https://jsplib.org, submission DOFP2026 (issue 52)|
|lta89|761937|761937|JSPLib, https://jsplib.org, submission DOFP2026 (issue 52)|
|lta90|761671|761671|JSPLib, https://jsplib.org, submission DOFP2026 (issue 52)|
|mt00|766329|766329|computed with OR-Tools (CP-SAT)|
|mt01|428900|428900|computed with OR-Tools (CP-SAT)|
|mt02|270437|270437|computed with OR-Tools (CP-SAT)|
|mt03|670943|670943|computed with OR-Tools (CP-SAT)|
|mt04|408633|408633|computed with OR-Tools (CP-SAT)|
|mt05|620171|620171|computed with OR-Tools (CP-SAT)|
|mt06|502510|502510|computed with OR-Tools (CP-SAT)|
|mt07|750360|750360|computed with OR-Tools (CP-SAT)|
|mt08|484451|484451|computed with OR-Tools (CP-SAT)|
|mt09|534811|534811|computed with OR-Tools (CP-SAT)|
|mt10|468304|468304|computed with OR-Tools (CP-SAT)|
|mt11|509503|509503|computed with OR-Tools (CP-SAT)|
|mt12|388715|388715|computed with OR-Tools (CP-SAT)|
|mt13|420576|420576|computed with OR-Tools (CP-SAT)|
|mt14|1115063|1115063|computed with OR-Tools (CP-SAT)|
|mt15|610946|610946|computed with OR-Tools (CP-SAT)|
|mt16|575843|575843|computed with OR-Tools (CP-SAT)|
|mt17|520426|520426|computed with OR-Tools (CP-SAT)|
|mt18|347889|347889|computed with OR-Tools (CP-SAT)|
|mt19|529239|529239|computed with OR-Tools (CP-SAT)|
|orb01|1059|1059|computed with OR-Tools (CP-SAT)|
|orb02|888|888|computed with OR-Tools (CP-SAT)|
|orb03|1005|1005|computed with OR-Tools (CP-SAT)|
|orb04|1005|1005|computed with OR-Tools (CP-SAT)|
|orb05|887|887|computed with OR-Tools (CP-SAT)|
|orb06|1010|1010|computed with OR-Tools (CP-SAT)|
|orb07|397|397|computed with OR-Tools (CP-SAT)|
|orb08|899|899|computed with OR-Tools (CP-SAT)|
|orb09|934|934|computed with OR-Tools (CP-SAT)|
|orb10|944|944|computed with OR-Tools (CP-SAT)|
|swv07|1592|1592|JSPLib, https://jsplib.org, submission DECVOR2026 (issue 45)|
|swv16|2924|2924|computed with OR-Tools (CP-SAT)|
|swv17|2794|2794|computed with OR-Tools (CP-SAT)|
|swv18|2852|2852|computed with OR-Tools (CP-SAT)|
|swv19|2843|2843|computed with OR-Tools (CP-SAT)|
|swv20|2823|2823|computed with OR-Tools (CP-SAT)|
|ta49|1958|1958|JSPLib, https://jsplib.org, submission XZC2026 (issue 35)|
