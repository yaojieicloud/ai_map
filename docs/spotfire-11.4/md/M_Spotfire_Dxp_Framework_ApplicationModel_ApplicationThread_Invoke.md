# ApplicationThreadInvoke Method

| ApplicationThreadInvoke Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Synchronously executes the specified delegate on the main application thread.Namespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ApplicationThread Class](T_Spotfire_Dxp_Framework_ApplicationModel_ApplicationThread.md)[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)