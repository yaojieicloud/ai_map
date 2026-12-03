# PanelCollectionTryGetPanelT Method (T)

| PanelCollectionTryGetPanelT Method (T) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Tries to get the panel of the specified type.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public bool TryGetPanel<T>( out T panel ) where T : Panel
```

##### Parameters
panelType:TThe reference to be set.
##### Type Parameters
T
##### Return Value
Type:Booleantrueif the panel was found, otherwisefalse.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[PanelCollection Class](T_Spotfire_Dxp_Application_PanelCollection.md)TryGetPanel Overload[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)