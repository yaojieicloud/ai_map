# ResultAccumulatorAddColumns Method (CalculationResultsIdentifier, DataTable, ColumnBuilder)

| ResultAccumulatorAddColumns Method (CalculationResultsIdentifier, DataTable, ColumnBuilder) | Spotfire 15.1 API Reference |
| --- | --- |
Adds a column to an existing table or replaces it if it already exist.Namespace:[Spotfire.Dxp.Application.Calculations](N_Spotfire_Dxp_Application_Calculations.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void AddColumns( CalculationResultsIdentifier id, DataTable table, ColumnBuilder builder )
```

##### Parameters
idType:[Spotfire.Dxp.Application.CalculationsCalculationResultsIdentifier](T_Spotfire_Dxp_Application_Calculations_CalculationResultsIdentifier.md)A unique identifier for this result.tableType:[Spotfire.Dxp.DataDataTable](T_Spotfire_Dxp_Data_DataTable.md)The[DataTable](T_Spotfire_Dxp_Data_DataTable.md)to insert the columns in.builderType:[Spotfire.Dxp.Data.ColumnsColumnBuilder](T_Spotfire_Dxp_Data_Columns_ColumnBuilder.md)A[ColumnBuilder](T_Spotfire_Dxp_Data_Columns_ColumnBuilder.md)containing the values that the column should contain. Column name will be made unique within this[DataTable](T_Spotfire_Dxp_Data_DataTable.md).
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ResultAccumulator Class](T_Spotfire_Dxp_Application_Calculations_ResultAccumulator.md)AddColumns Overload[Spotfire.Dxp.Application.Calculations Namespace](N_Spotfire_Dxp_Application_Calculations.md)