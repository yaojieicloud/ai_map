# FilterBaseCreateActionT Method

| FilterBaseCreateActionT Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Creates a standard modfiy action that handles the documentNodeHandle.Namespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
protected Action CreateAction<T>( Action<T> action ) where T : FilterBase
```

##### Parameters
actionType:SystemActionTThe action taking an param of type T.
##### Type Parameters
TThe type of the node.
##### Return Value
Type:ActionAn action.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0
## See Also

---

##### Reference
[FilterBase Class](T_Spotfire_Dxp_Application_Filters_FilterBase.md)[Spotfire.Dxp.Application.Filters Namespace](N_Spotfire_Dxp_Application_Filters.md)