# ResultAccumulatorAddTable Method (CalculationResultsIdentifier, String, IEnumerableColumnBuilder)

| ResultAccumulatorAddTable Method (CalculationResultsIdentifier, String, IEnumerableColumnBuilder) | Spotfire 15.1 API Reference |
| --- | --- |
Adds a completely new[DataTable](T_Spotfire_Dxp_Data_DataTable.md)consisting of the columns provided here or replaces them if the table already exists.Namespace:[Spotfire.Dxp.Application.Calculations](N_Spotfire_Dxp_Application_Calculations.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void AddTable( CalculationResultsIdentifier id, string tableName, IEnumerable<ColumnBuilder> newColumns )
```

##### Parameters
idType:[Spotfire.Dxp.Application.CalculationsCalculationResultsIdentifier](T_Spotfire_Dxp_Application_Calculations_CalculationResultsIdentifier.md)A unique identifier for this result.tableNameType:SystemStringThe name of the[DataTable](T_Spotfire_Dxp_Data_DataTable.md)to create. If the table exists and is given another name it will be renamed. If

            the name is not unique it will be made unique.newColumnsType:System.Collections.GenericIEnumerable[ColumnBuilder](T_Spotfire_Dxp_Data_Columns_ColumnBuilder.md)[ColumnBuilder](T_Spotfire_Dxp_Data_Columns_ColumnBuilder.md)instances containing the values that the columns should contain. Column names will be made unique within the table.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| NotSupportedException | If multiple calls are made with the sameidbut differingtableName. |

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
[ResultAccumulator Class](T_Spotfire_Dxp_Application_Calculations_ResultAccumulator.md)AddTable Overload[Spotfire.Dxp.Application.Calculations Namespace](N_Spotfire_Dxp_Application_Calculations.md)