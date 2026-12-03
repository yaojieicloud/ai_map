# ProgressExecuteSubtask Method (String, Int64, String, ProgressOperation)

| ProgressExecuteSubtask Method (String, Int64, String, ProgressOperation) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Starts a new determinate subtask, that is, a subtask in which the

             extent of the operation is known, for example that it requiresxsteps to be performed.Namespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public void ExecuteSubtask( string title, long totalSteps, string progressDescription, ProgressOperation operation )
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
operationType:[Spotfire.Dxp.Framework.ApplicationModelProgressOperation](T_Spotfire_Dxp_Framework_ApplicationModel_ProgressOperation.md)The operation to execute. The operation may

             either be defined as an anonymous delegate or a local method wrapped 

             in a[ProgressOperation](T_Spotfire_Dxp_Framework_ApplicationModel_ProgressOperation.md). This parameter may not be null.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | If eithertitle,progressDescription, oroperationisnull. |
| ArgumentOutOfRangeException | IftotalStepsis negative. |
| FormatException | IfprogressDescriptioncontains more than two placeholders. |

## Remarks

---
It is recommended for this method to be used

             when a subtask covers a loop consisting of a known number of 

             iterations. In such cases each step of the loop reports one unit of

             progress to the operation, using the method[TryReportProgress](M_Spotfire_Dxp_Framework_ApplicationModel_Progress_TryReportProgress.md).
## Examples

---
Use this method as follows:C#
```csharp
ProgressService progressService = GetService<ProgressService>(); progressService.ExecuteWithProgress("Opening File", delegate { // Do some work // ... ProgressService.CurrentProgress.ExecuteSubtask( "Sub task", stepCount, "Step {0} of {1}", delegate { // Perform subtask for (int i = 0; i < stepCount; i++) { // Do something // ... ProgressService.CurrentProgress.TryReportProgress(); ProgressService.CurrentProgress.CheckCancel(); } }); // Do more work // ... }
```

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Progress Class](T_Spotfire_Dxp_Framework_ApplicationModel_Progress.md)ExecuteSubtask Overload[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)