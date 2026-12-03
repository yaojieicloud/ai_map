# ResultAccumulatorAddColumns Method (CalculationResultsIdentifier, DataTable, IEnumerableColumnBuilder)

| ResultAccumulatorAddColumns Method (CalculationResultsIdentifier, DataTable, IEnumerableColumnBuilder) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Adds columns to an existing table or replaces them if they already exist.Namespace:[Spotfire.Dxp.Application.Calculations](N_Spotfire_Dxp_Application_Calculations.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public void AddColumns( CalculationResultsIdentifier id, DataTable table, IEnumerable<ColumnBuilder> columns )
```

##### Parameters
idType:[Spotfire.Dxp.Application.CalculationsCalculationResultsIdentifier](T_Spotfire_Dxp_Application_Calculations_CalculationResultsIdentifier.md)A unique identifier for this result.tableType:[Spotfire.Dxp.DataDataTable](T_Spotfire_Dxp_Data_DataTable.md)The[DataTable](T_Spotfire_Dxp_Data_DataTable.md)to insert the columns in.columnsType:System.Collections.GenericIEnumerable[ColumnBuilder](T_Spotfire_Dxp_Data_Columns_ColumnBuilder.md)The[ColumnBuilder](T_Spotfire_Dxp_Data_Columns_ColumnBuilder.md)instances containing the values that the columns should contain. Column names will be made unique within this[DataTable](T_Spotfire_Dxp_Data_DataTable.md).
## Exceptions

---

| Exception | Condition |
| --- | --- |
| NotSupportedException | If multiple calls are made with the sameidbut differingtable. |

## Remarks

---
This method can be called multiple times with new builders to add to the sameidwithin a calculation.

            In that case they all need to reference the same table.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ResultAccumulator Class](T_Spotfire_Dxp_Application_Calculations_ResultAccumulator.md)AddColumns Overload[Spotfire.Dxp.Application.Calculations Namespace](N_Spotfire_Dxp_Application_Calculations.md)