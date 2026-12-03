# CustomNodesAddNewIfNeededT Method

| CustomNodesAddNewIfNeededT Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Adds a new node of the specified type if required.

            If a node of the specified type is already present in the collection,

            it is returned and nothing is added.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[CustomNodes Class](T_Spotfire_Dxp_Application_CustomNodes.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)