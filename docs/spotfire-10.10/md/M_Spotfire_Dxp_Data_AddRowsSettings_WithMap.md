# AddRowsSettingsWithMap Method

| AddRowsSettingsWithMap Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Creates a copy of this[AddRowsSettings](T_Spotfire_Dxp_Data_AddRowsSettings.md)instance, with a new[Map](P_Spotfire_Dxp_Data_AddRowsSettings_Map.md).Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public AddRowsSettings WithMap( IDictionary<DataColumnSignature, DataColumnSignature> map )
```

##### Parameters
mapType:System.Collections.GenericIDictionary[DataColumnSignature](T_Spotfire_Dxp_Data_DataColumnSignature.md),[DataColumnSignature](T_Spotfire_Dxp_Data_DataColumnSignature.md)A map matching columns from the original data to columns in the added data.
##### Return Value
Type:[AddRowsSettings](T_Spotfire_Dxp_Data_AddRowsSettings.md)A new instance of[AddRowsSettings](T_Spotfire_Dxp_Data_AddRowsSettings.md).
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[AddRowsSettings Class](T_Spotfire_Dxp_Data_AddRowsSettings.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)