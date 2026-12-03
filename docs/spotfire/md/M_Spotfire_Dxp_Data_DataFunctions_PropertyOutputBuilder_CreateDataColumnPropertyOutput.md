# PropertyOutputBuilderCreateDataColumnPropertyOutput Method

| PropertyOutputBuilderCreateDataColumnPropertyOutput Method | Spotfire 15.1 API Reference |
| --- | --- |
Create a[PropertyOutputBuilder](T_Spotfire_Dxp_Data_DataFunctions_PropertyOutputBuilder.md)where a data column property is used as output.Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static PropertyOutputBuilder CreateDataColumnPropertyOutput( string propertyName, DataColumn dataColumn )
```

##### Parameters
propertyNameType:SystemStringThe name of the property to use as output.dataColumnType:[Spotfire.Dxp.DataDataColumn](T_Spotfire_Dxp_Data_DataColumn.md)The data column where the property should be set.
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