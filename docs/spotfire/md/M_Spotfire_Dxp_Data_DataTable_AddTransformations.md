# DataTableAddTransformations Method

| DataTableAddTransformations Method | Spotfire 15.1 API Reference |
| --- | --- |
Adds a sequence of transformations to the table. The transformation will be applied on the source columns in the table

            (i.e., the columns originating from a data source or the result of an add columns or add rows operation.)

            Calculated columns will not be affected.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataTable Class](T_Spotfire_Dxp_Data_DataTable.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)