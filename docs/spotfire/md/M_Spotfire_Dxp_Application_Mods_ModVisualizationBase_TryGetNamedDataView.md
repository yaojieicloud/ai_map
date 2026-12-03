# ModVisualizationBaseTryGetNamedDataView Method

| ModVisualizationBaseTryGetNamedDataView Method | Spotfire 15.1 API Reference |
| --- | --- |
Try to get a named data view.Namespace:[Spotfire.Dxp.Application.Mods](N_Spotfire_Dxp_Application_Mods.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool TryGetNamedDataView( string name, out ModDataViewVisualization namedDataView )
```

##### Parameters
nameType:SystemStringThe name as defined in the manifest.namedDataViewType:[Spotfire.Dxp.Application.ModsModDataViewVisualization](T_Spotfire_Dxp_Application_Mods_ModDataViewVisualization.md)The data view, ornullif the view does not exist.
##### Return Value
Type:Booleantrueif the data view was found, otherwisefalse.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8
## See Also

---

##### Reference
[ModVisualizationBase Class](T_Spotfire_Dxp_Application_Mods_ModVisualizationBase.md)[Spotfire.Dxp.Application.Mods Namespace](N_Spotfire_Dxp_Application_Mods.md)