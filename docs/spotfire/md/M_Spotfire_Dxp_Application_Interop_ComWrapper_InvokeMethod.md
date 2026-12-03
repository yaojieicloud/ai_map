# ComWrapperInvokeMethod Method

| ComWrapperInvokeMethod Method | Spotfire 15.1 API Reference |
| --- | --- |
Invokes the method with the specified methodName on the wrapped COM-object.Namespace:[Spotfire.Dxp.Application.Interop](N_Spotfire_Dxp_Application_Interop.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected Object InvokeMethod( string methodName, params Object[] arguments )
```

##### Parameters
methodNameType:SystemStringThe method name.argumentsType:SystemObjectThe arguments
##### Return Value
Type:ObjectThe return value from the method.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| TargetInvocationException | If the invoked method throws an exception. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ComWrapper Class](T_Spotfire_Dxp_Application_Interop_ComWrapper.md)[Spotfire.Dxp.Application.Interop Namespace](N_Spotfire_Dxp_Application_Interop.md)