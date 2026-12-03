# AddRowsSettingsWithCreatedRowSourceColumn Method

| AddRowsSettingsWithCreatedRowSourceColumn Method | Spotfire 15.1 API Reference |
| --- | --- |
Creates a copy of this[AddRowsSettings](T_Spotfire_Dxp_Data_AddRowsSettings.md)instance, where[CreateNewSourceColumn](P_Spotfire_Dxp_Data_AddRowsSettings_CreateNewSourceColumn.md)istrue.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public AddRowsSettings WithCreatedRowSourceColumn( string rowSourceColumnName, string newRowSourceValue, string originalRowSourceValue )
```

##### Parameters
rowSourceColumnNameType:SystemStringThe name of the column that will be created to indicate the source of the rows. This column must be of the String DataType.newRowSourceValueType:SystemStringThe value that rows corresponding to added data in the row source column should get.originalRowSourceValueType:SystemStringThe value that rows corresponding to original data in the row source column should get.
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