# AddColumnsSettingsWithMap Method

| AddColumnsSettingsWithMap Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Creates a copy of this[AddColumnsSettings](T_Spotfire_Dxp_Data_AddColumnsSettings.md)instance, with a new[Map](P_Spotfire_Dxp_Data_AddColumnsSettings_Map.md).Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public AddColumnsSettings WithMap( IDictionary<DataColumnSignature, DataColumnSignature> map )
```

##### Parameters
mapType:System.Collections.GenericIDictionary[DataColumnSignature](T_Spotfire_Dxp_Data_DataColumnSignature.md),[DataColumnSignature](T_Spotfire_Dxp_Data_DataColumnSignature.md)A map matching columns from the original data to columns in the added data.
##### Return Value
Type:[AddColumnsSettings](T_Spotfire_Dxp_Data_AddColumnsSettings.md)A new instance of[AddColumnsSettings](T_Spotfire_Dxp_Data_AddColumnsSettings.md).
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[AddColumnsSettings Class](T_Spotfire_Dxp_Data_AddColumnsSettings.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)