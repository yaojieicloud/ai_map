# AddColumnsSettingsWithMap Method

| AddColumnsSettingsWithMap Method | Spotfire 15.1 API Reference |
| --- | --- |
Creates a copy of this[AddColumnsSettings](T_Spotfire_Dxp_Data_AddColumnsSettings.md)instance, with a new[Map](P_Spotfire_Dxp_Data_AddColumnsSettings_Map.md).Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[AddColumnsSettings Class](T_Spotfire_Dxp_Data_AddColumnsSettings.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)