# ComWrapperInvokeMethod Method

| ComWrapperInvokeMethod Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Invokes the method with the specified methodName on the wrapped COM-object.Namespace:[Spotfire.Dxp.Application.Interop](N_Spotfire_Dxp_Application_Interop.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ComWrapper Class](T_Spotfire_Dxp_Application_Interop_ComWrapper.md)[Spotfire.Dxp.Application.Interop Namespace](N_Spotfire_Dxp_Application_Interop.md)