# ProgressCheckCancel Method

| ProgressCheckCancel Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Checks if the current progress operation has been canceled by the user

            and if so, throws a[ProgressCanceledException](T_Spotfire_Dxp_Framework_ApplicationModel_ProgressCanceledException.md).Namespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public abstract void CheckCancel()
```

## Exceptions

---

| Exception | Condition |
| --- | --- |
| [ProgressCanceledException](T_Spotfire_Dxp_Framework_ApplicationModel_ProgressCanceledException.md) | If the progress has been canceled by the user through a user interface associated with the progress. |

## Remarks

---
Call this method when an operation under progress may be canceled

            by users through a user interface. In cases where the operation has 

            been canceled, an exception of type[ProgressCanceledException](T_Spotfire_Dxp_Framework_ApplicationModel_ProgressCanceledException.md)is thrown.
Note that the frequency of calls to this method affects the responsiveness of a cancel button in the progress user interface, for example in a progress dialog. It is therefore highly recommended to make calls to this method as often as possible for the cancellation to appear responsive. Never calling this method during your operation, disables users to be able to cancel the operation.

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Progress Class](T_Spotfire_Dxp_Framework_ApplicationModel_Progress.md)[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)