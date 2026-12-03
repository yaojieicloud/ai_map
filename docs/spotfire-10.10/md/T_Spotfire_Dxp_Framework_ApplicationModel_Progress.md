# Progress Class

| Progress Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Represents progress of an operation that has been started through a

            call to the[ExecuteWithProgress(String, String, ProgressOperation)](M_Spotfire_Dxp_Framework_ApplicationModel_ProgressService_ExecuteWithProgress.md).
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Framework.ApplicationModelProgressNamespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public abstract class Progress
```

The Progress type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [BeginSubtask](M_Spotfire_Dxp_Framework_ApplicationModel_Progress_BeginSubtask.md) | Starts a new determinate subtask, that is, a subtask in which the extent of the operation is known, for example that it requires x steps to be performed. |
|   | [CheckCancel](M_Spotfire_Dxp_Framework_ApplicationModel_Progress_CheckCancel.md) | Checks if the current progress operation has been canceled by the user and if so, throws a ProgressCanceledException. |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | [ExecuteSubtask(String)](M_Spotfire_Dxp_Framework_ApplicationModel_Progress_ExecuteSubtask.md) | Marks the start of a new subtask. |
|   | [ExecuteSubtask(String, ProgressOperation)](M_Spotfire_Dxp_Framework_ApplicationModel_Progress_ExecuteSubtask_1.md) | Starts a new continuous subtask, that is, a subtask in which the extent of the operation is either not known or not of interest. |
|   | [ExecuteSubtask(String, Int64, String, ProgressOperation)](M_Spotfire_Dxp_Framework_ApplicationModel_Progress_ExecuteSubtask_2.md) | Starts a new determinate subtask, that is, a subtask in which the extent of the operation is known, for example that it requires x steps to be performed. |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [TryReportProgress](M_Spotfire_Dxp_Framework_ApplicationModel_Progress_TryReportProgress.md) | Reports one unit of progress to the currently executing subtask. |
|   | [TryReportProgress(Int64)](M_Spotfire_Dxp_Framework_ApplicationModel_Progress_TryReportProgress_1.md) | Report one or more steps of progress to the currently executing subtask. |
Top
## Remarks

---
Within the extent of a progress, sub tasks (that is, sub operations) may be 

            executed. Sub tasks can be nested in a way that forms a tree

            where the progress object is the root node. When executed, each node in

            this tree is visited depth first, and the operation associated with each

            node is executed. Sub tasks are executed with one of the 

            ExecuteSubtask method in this class.
It is possible to access the currently ongoing progress object through a call to CurrentProgress. Using this object, new sub tasks can be created, progress can be reported, and one can check for cancellations of the progress. In cases where no progress has been created through a call to ExecuteWithProgress(String, String, ProgressOperation), a default progress object is returned using which operations can be executed. Note, however, that no progress dialog is associated with this default progress object.

It is important to note that all code executed with progress is executed within a worker thread. Unhandled exceptions that may occur in this thread, are re-thrown in the main application thread wrapped in a TargetInvocationException.

This class cannot be extended through inheritance.

## Examples

---
The following example shows an operation containing a subtask being

            executed with progress.C#
```csharp
ProgressService progressService = GetService<ProgressService>(); progressService.ExecuteWithProgress("Opening File", delegate { // Do some work // ... ProgressService.CurrentProgress.ExecuteSubtask( "Sub task", stepCount, "Step {0} of {1}", delegate { try { // Perform subtask for (int i = 0; i < stepCount; i++) { // Do something // ... ProgressService.CurrentProgress.TryReportProgress(); ProgressService.CurrentProgress.CheckCancel(); } } catch (ProgressOperationCanceledException) { // Handle exception } finally { // Perform Cleanup } }); // Do more work // ... }
```

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)[Spotfire.Dxp.Framework.ApplicationModelProgressService](T_Spotfire_Dxp_Framework_ApplicationModel_ProgressService.md)[Spotfire.Dxp.Framework.ApplicationModelProgressCanceledException](T_Spotfire_Dxp_Framework_ApplicationModel_ProgressCanceledException.md)