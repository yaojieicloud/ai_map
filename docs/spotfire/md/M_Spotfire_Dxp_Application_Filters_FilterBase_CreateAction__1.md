# FilterBaseCreateActionT Method

| FilterBaseCreateActionT Method | Spotfire 15.1 API Reference |
| --- | --- |
Creates a standard modfiy action that handles the documentNodeHandle.Namespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[FilterBase Class](T_Spotfire_Dxp_Application_Filters_FilterBase.md)[Spotfire.Dxp.Application.Filters Namespace](N_Spotfire_Dxp_Application_Filters.md)