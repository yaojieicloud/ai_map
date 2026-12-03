# ProgressService Class

| ProgressService Class | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Allows operations to be executed with progress information.
## Inheritance Hierarchy

---
SystemObjectDedicatedThreadAccessibleDedicatedThreadServiceSpotfire.Dxp.Framework.ApplicationModelProgressServiceNamespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | [ExecuteWithProgress](M_Spotfire_Dxp_Framework_ApplicationModel_ProgressService_ExecuteWithProgress.md) | Creates a new Progress object and executes the given top-level operation in the context of that progress. |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)