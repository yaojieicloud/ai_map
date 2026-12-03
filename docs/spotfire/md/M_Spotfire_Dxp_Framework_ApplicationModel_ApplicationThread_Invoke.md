# ApplicationThreadInvoke Method

| ApplicationThreadInvoke Method | Spotfire 15.1 API Reference |
| --- | --- |
Synchronously executes the specified delegate on the main application thread.Namespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public abstract void Invoke( ApplicationInvocation method )
```

##### Parameters
methodType:[Spotfire.Dxp.Framework.ApplicationModelApplicationInvocation](T_Spotfire_Dxp_Framework_ApplicationModel_ApplicationInvocation.md)The code to invoke. May not be null.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | Ifmethodis null. |
| TargetInvocationException | If any exception is thrown by the specified method. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ApplicationThread Class](T_Spotfire_Dxp_Framework_ApplicationModel_ApplicationThread.md)[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)