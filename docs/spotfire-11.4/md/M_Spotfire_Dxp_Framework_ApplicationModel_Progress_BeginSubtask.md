# ProgressBeginSubtask Method

| ProgressBeginSubtask Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Starts a new determinate subtask, that is, a subtask in which the

             extent of the operation is known, for example that it requiresxsteps to be performed.Namespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public IDisposable BeginSubtask( string title, long totalSteps, string progressDescription )
```

##### Parameters
titleType:SystemStringA user-friendly representation of what the sub

             task performs. May not be null.totalStepsType:SystemInt64The number of steps in this operation.progressDescriptionType:SystemStringA description of the progress of the operation. This parameters

             allows for two placeholders to be included. The first placeholder, 

             if included, will be replaced with a number representing the amount 

             of progress reported to the subtask through calls to the[TryReportProgress](M_Spotfire_Dxp_Framework_ApplicationModel_Progress_TryReportProgress.md)method. 

             The placeholders are passed in as{0}and{1}, for example"Performed {0} read operation {1}". 

             Note that passing more than two placeholder causes an exception of 

             typeFormatExceptionto be thrown.
This parameter may not be null.

##### Return Value
Type:IDisposableAn object that controls the span of the subtask. This object must be disposed 

             in order to signal that the subtask is completed.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | If eithertitle, orprogressDescriptionisnull. |
| ArgumentOutOfRangeException | IftotalStepsis negative. |
| FormatException | IfprogressDescriptioncontains more than two placeholders. |

## Remarks

---
This method provides an alternative API to the corresponding ExecuteSubtask() method.

             

             It is recommended for this method to be used

             when a subtask covers a loop consisting of a known number of 

             iterations. In such cases each step of the loop reports one unit of

             progress to the operation, using the method[TryReportProgress](M_Spotfire_Dxp_Framework_ApplicationModel_Progress_TryReportProgress.md).
## Examples

---
Use this method as follows:C#
```csharp
ProgressService progressService = GetService<ProgressService>(); progressService.ExecuteWithProgress("Opening File", delegate { // Do some work // ... using(ProgressService.CurrentProgress.BeginSubtask( "Sub task", stepCount, "Step {0} of {1}")) { // Perform subtask for (int i = 0; i < stepCount; i++) { // Do something // ... ProgressService.CurrentProgress.TryReportProgress(); ProgressService.CurrentProgress.CheckCancel(); } } // Do more work // ... }
```

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Progress Class](T_Spotfire_Dxp_Framework_ApplicationModel_Progress.md)[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)