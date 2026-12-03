# FilterBaseCreateActionT Method

| FilterBaseCreateActionT Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Creates a standard modfiy action that handles the documentNodeHandle.Namespace:[Spotfire.Dxp.Application.Filters](N_Spotfire_Dxp_Application_Filters.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10
## See Also

---

##### Reference
[FilterBase Class](T_Spotfire_Dxp_Application_Filters_FilterBase.md)[Spotfire.Dxp.Application.Filters Namespace](N_Spotfire_Dxp_Application_Filters.md)