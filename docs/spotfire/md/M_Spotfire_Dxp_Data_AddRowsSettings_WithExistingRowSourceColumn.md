# AddRowsSettingsWithExistingRowSourceColumn Method

| AddRowsSettingsWithExistingRowSourceColumn Method | Spotfire 15.1 API Reference |
| --- | --- |
Creates a copy of this[AddRowsSettings](T_Spotfire_Dxp_Data_AddRowsSettings.md)instance, where[UseExistingSourceColumn](P_Spotfire_Dxp_Data_AddRowsSettings_UseExistingSourceColumn.md)istrue.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[AddRowsSettings Class](T_Spotfire_Dxp_Data_AddRowsSettings.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)