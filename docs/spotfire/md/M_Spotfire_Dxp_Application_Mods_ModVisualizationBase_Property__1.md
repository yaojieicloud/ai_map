# ModVisualizationBasePropertyTValue Method

| ModVisualizationBasePropertyTValue Method | Spotfire 15.1 API Reference |
| --- | --- |
Gets the mod property with the specifiedname, ornullif no such property

            of the specified typeTValueexists.Namespace:[Spotfire.Dxp.Application.Mods](N_Spotfire_Dxp_Application_Mods.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public ModProperty<TValue> Property<TValue>( string name )
```

##### Parameters
nameType:SystemStringThe name of the mod property, as defined in the mod-manifest.json.
##### Type Parameters
TValueThe type of the mod property value.
##### Return Value
Type:[ModProperty](T_Spotfire_Dxp_Application_Mods_ModProperty_1.md)TValueAn object representing the mod property, ornull.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8
## See Also

---

##### Reference
[ModVisualizationBase Class](T_Spotfire_Dxp_Application_Mods_ModVisualizationBase.md)[Spotfire.Dxp.Application.Mods Namespace](N_Spotfire_Dxp_Application_Mods.md)