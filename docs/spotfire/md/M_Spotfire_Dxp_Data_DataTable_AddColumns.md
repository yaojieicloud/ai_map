# DataTableAddColumns Method

| DataTableAddColumns Method | Spotfire 15.1 API Reference |
| --- | --- |
Adds columns from the columns retrieved from thedataSourceusing the settings in thesettingsparameter. Use[CreateFileDataSource(String)](M_Spotfire_Dxp_Data_DataManager_CreateFileDataSource.md)to create a data

            source from a file path.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public ColumnsChangedResult AddColumns( DataSource dataSource, AddColumnsSettings settings )
```

##### Parameters
dataSourceType:[Spotfire.Dxp.DataDataSource](T_Spotfire_Dxp_Data_DataSource.md)The data source to retrieve the new

            columns from.settingsType:[Spotfire.Dxp.DataAddColumnsSettings](T_Spotfire_Dxp_Data_AddColumnsSettings.md)The settings to use when adding the columns

            to the current table.
##### Return Value
Type:[ColumnsChangedResult](T_Spotfire_Dxp_Data_ColumnsChangedResult.md)Information about the changes that occured in the

            table.
## Remarks

---
If thesettingsspecifies a join condition

            based on a calculated column, that column must be frozen. See[Freeze](M_Spotfire_Dxp_Data_CalculatedColumn_Freeze.md).
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataTable Class](T_Spotfire_Dxp_Data_DataTable.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)