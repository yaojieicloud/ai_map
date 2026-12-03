# DataTableAddTransformations Method

| DataTableAddTransformations Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Adds a sequence of transformations to the table. The transformation will be applied on the source columns in the table

            (i.e., the columns originating from a data source or the result of an add columns or add rows operation.)

            Calculated columns will not be affected.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public ColumnsChangedResult AddTransformations( IEnumerable<DataTransformation> transformations )
```

##### Parameters
transformationsType:System.Collections.GenericIEnumerable[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md)The transformations.
##### Return Value
Type:[ColumnsChangedResult](T_Spotfire_Dxp_Data_ColumnsChangedResult.md)Information about the changes that occured in the table.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataTable Class](T_Spotfire_Dxp_Data_DataTable.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)