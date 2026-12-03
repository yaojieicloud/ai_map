# AddRowsSettingsWithCreatedRowSourceColumn Method

| AddRowsSettingsWithCreatedRowSourceColumn Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Creates a copy of this[AddRowsSettings](T_Spotfire_Dxp_Data_AddRowsSettings.md)instance, where[CreateNewSourceColumn](P_Spotfire_Dxp_Data_AddRowsSettings_CreateNewSourceColumn.md)istrue.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[AddRowsSettings Class](T_Spotfire_Dxp_Data_AddRowsSettings.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)