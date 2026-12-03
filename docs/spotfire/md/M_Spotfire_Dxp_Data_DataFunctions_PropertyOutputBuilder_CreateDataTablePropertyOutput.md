# PropertyOutputBuilderCreateDataTablePropertyOutput Method

| PropertyOutputBuilderCreateDataTablePropertyOutput Method | Spotfire 15.1 API Reference |
| --- | --- |
Create a[PropertyOutputBuilder](T_Spotfire_Dxp_Data_DataFunctions_PropertyOutputBuilder.md)where a datatable property is used as output.Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static PropertyOutputBuilder CreateDataTablePropertyOutput( string propertyName, DataTable dataTable )
```

##### Parameters
propertyNameType:SystemStringThe name of the property to use as output.dataTableType:[Spotfire.Dxp.DataDataTable](T_Spotfire_Dxp_Data_DataTable.md)The data table where the property should be set.
##### Return Value
Type:[PropertyOutputBuilder](T_Spotfire_Dxp_Data_DataFunctions_PropertyOutputBuilder.md)The newly created[PropertyOutputBuilder](T_Spotfire_Dxp_Data_DataFunctions_PropertyOutputBuilder.md)
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[PropertyOutputBuilder Class](T_Spotfire_Dxp_Data_DataFunctions_PropertyOutputBuilder.md)[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)