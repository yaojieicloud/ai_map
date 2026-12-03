# CustomNodesAddNewIfNeededT Method

| CustomNodesAddNewIfNeededT Method | Spotfire 15.1 API Reference |
| --- | --- |
Adds a new node of the specified type if required.

            If a node of the specified type is already present in the collection,

            it is returned and nothing is added.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public T AddNewIfNeeded<T>() where T : new(), CustomNode
```

##### Type Parameters
T
##### Return Value
Type:TA node of the speicifed type.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[CustomNodes Class](T_Spotfire_Dxp_Application_CustomNodes.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)