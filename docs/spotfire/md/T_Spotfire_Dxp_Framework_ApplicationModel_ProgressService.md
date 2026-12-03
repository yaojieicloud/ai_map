# ProgressService Class

| ProgressService Class | Spotfire 15.1 API Reference |
| --- | --- |
Allows operations to be executed with progress information.
## Inheritance Hierarchy

---
SystemObjectDedicatedThreadAccessibleDedicatedThreadServiceSpotfire.Dxp.Framework.ApplicationModelProgressServiceNamespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public abstract class ProgressService : DedicatedThreadService
```

The ProgressService type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [BackgroundProgresses](P_Spotfire_Dxp_Framework_ApplicationModel_ProgressService_BackgroundProgresses.md) | Gets the progress operations currently running in the background. |
|   | [CurrentProgress](P_Spotfire_Dxp_Framework_ApplicationModel_ProgressService_CurrentProgress.md) | Gets the progress object associated to the executing thread to which progress can be reported. The progress object is typically created through a call to ExecuteWithProgress(String, String, ProgressOperation). If no such call has been made a default progress object is returned. Any progress that is reported to the default progress is ignored |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | [ExecuteWithProgress](M_Spotfire_Dxp_Framework_ApplicationModel_ProgressService_ExecuteWithProgress.md) | Creates a new Progress object and executes the given top-level operation in the context of that progress. |
|   | [ExecuteWithProgressOrSubtask](M_Spotfire_Dxp_Framework_ApplicationModel_ProgressService_ExecuteWithProgressOrSubtask.md) | Either creates a new Progress object and executes the given top-level operation in the context of that progress or creates a new subtask if a progress is already running. |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Remarks

---
An instance of this class is available as a service and can be
            accessed through the GetService() method available on all document nodes
            and on the[AnalysisApplication](T_Spotfire_Dxp_Application_AnalysisApplication.md).
This class cannot be extended through inheritance.

## Examples

---
The following example shows an operation containing a sub task being
            executed with progress.C#
```csharp
ProgressService progressService = GetService<ProgressService>(); progressService.ExecuteWithProgress("Opening File", "Task description", delegate { // Do some work // ... ProgressService.CurrentProgress.ExecuteSubtask( "Sub task", stepCount, "Step {0} of {1}", delegate { try { // Perform sub task for (int i = 0; i < stepCount; i++) { // Do something // ... ProgressService.CurrentProgress.TryReportProgress(); ProgressService.CurrentProgress.CheckCancel(); } } catch (CanceledException) { // Handle exception } finally { // Perform Cleanup } }); // Do more work // ... }
```

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)