# DataTableSelect Method

| DataTableSelect Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Returns the rows that matches the where clause expression.

            The expression must be a boolean Spotfire expression.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public RowSelection Select( string whereClause )
```

##### Parameters
whereClauseType:SystemStringA where clause expression.
##### Return Value
Type:[RowSelection](T_Spotfire_Dxp_Data_RowSelection.md)The rows that matches the expression.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| [ExpressionException](T_Spotfire_Dxp_Data_Exceptions_ExpressionException.md) | Thrown if the argument is not a valid where clause. |
| InvalidOperationException | Thrown if invoked on a DataView. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataTable Class](T_Spotfire_Dxp_Data_DataTable.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)