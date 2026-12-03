# PropertyOutputBuilderCreateDataTablePropertyOutput Method

| PropertyOutputBuilderCreateDataTablePropertyOutput Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Create a[PropertyOutputBuilder](T_Spotfire_Dxp_Data_DataFunctions_PropertyOutputBuilder.md)where a datatable property is used as output.Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[PropertyOutputBuilder Class](T_Spotfire_Dxp_Data_DataFunctions_PropertyOutputBuilder.md)[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)