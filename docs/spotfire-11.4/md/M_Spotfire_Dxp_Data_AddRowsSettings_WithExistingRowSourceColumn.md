# AddRowsSettingsWithExistingRowSourceColumn Method

| AddRowsSettingsWithExistingRowSourceColumn Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Creates a copy of this[AddRowsSettings](T_Spotfire_Dxp_Data_AddRowsSettings.md)instance, where[UseExistingSourceColumn](P_Spotfire_Dxp_Data_AddRowsSettings_UseExistingSourceColumn.md)istrue.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public AddRowsSettings WithExistingRowSourceColumn( string rowSourceColumnName, string newRowSourceValue )
```

##### Parameters
rowSourceColumnNameType:SystemStringThe existing column in the original data that should be used to indicate the source of the rows. This column must

            be of the String DataType and not be mapped.newRowSourceValueType:SystemStringThe value that rows corresponding to added data in the row source column should get.
##### Return Value
Type:[AddRowsSettings](T_Spotfire_Dxp_Data_AddRowsSettings.md)A new instance of[AddRowsSettings](T_Spotfire_Dxp_Data_AddRowsSettings.md).
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[AddRowsSettings Class](T_Spotfire_Dxp_Data_AddRowsSettings.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)