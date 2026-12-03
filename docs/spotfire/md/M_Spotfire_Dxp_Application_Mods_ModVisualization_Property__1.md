# ModVisualizationPropertyTValue Method

| ModVisualizationPropertyTValue Method | Spotfire 15.1 API Reference |
| --- | --- |
Gets the Mod Property with the specifiedname, or null if no such property

            of the specified typeTValueexists.Namespace:[Spotfire.Dxp.Application.Mods](N_Spotfire_Dxp_Application_Mods.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public ModProperty<TValue> Property<TValue>( string name )
```

##### Parameters
nameType:SystemStringThe name of the Mod Property, as defined in the mod-manifest.json.
##### Type Parameters
TValueThe type of the Mod Property value.
##### Return Value
Type:[ModProperty](T_Spotfire_Dxp_Application_Mods_ModProperty_1.md)TValueAn object representing the Mod Property, or null.
## Version Information

---

##### 
Supported in: 14.7, 14.6, 14.5
## See Also

---

##### Reference
[ModVisualization Class](T_Spotfire_Dxp_Application_Mods_ModVisualization.md)[Spotfire.Dxp.Application.Mods Namespace](N_Spotfire_Dxp_Application_Mods.md)