# ComWrapperInvokeMethod Method

| ComWrapperInvokeMethod Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Invokes the method with the specified methodName on the wrapped COM-object.Namespace:[Spotfire.Dxp.Application.Interop](N_Spotfire_Dxp_Application_Interop.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ComWrapper Class](T_Spotfire_Dxp_Application_Interop_ComWrapper.md)[Spotfire.Dxp.Application.Interop Namespace](N_Spotfire_Dxp_Application_Interop.md)