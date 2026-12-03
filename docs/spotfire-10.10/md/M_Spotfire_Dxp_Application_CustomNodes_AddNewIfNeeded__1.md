# CustomNodesAddNewIfNeededT Method

| CustomNodesAddNewIfNeededT Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Adds a new node of the specified type if required.

            If a node of the specified type is already present in the collection,

            it is returned and nothing is added.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[CustomNodes Class](T_Spotfire_Dxp_Application_CustomNodes.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)