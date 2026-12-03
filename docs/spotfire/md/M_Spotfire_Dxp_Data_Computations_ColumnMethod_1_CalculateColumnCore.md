# ColumnMethodTCalculateColumnCore Method

| ColumnMethodTCalculateColumnCore Method | Spotfire 15.1 API Reference |
| --- | --- |
Calculates the column from the input column arguments by adding

            the row values to the column builder.Namespace:[Spotfire.Dxp.Data.Computations](N_Spotfire_Dxp_Data_Computations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected abstract void CalculateColumnCore( ColumnBuilder<T> columnBuilder, int rowCount, IList<IDataColumn> arguments )
```

##### Parameters
columnBuilderType:[Spotfire.Dxp.Data.ColumnsColumnBuilder](T_Spotfire_Dxp_Data_Columns_ColumnBuilder_1.md)[T](T_Spotfire_Dxp_Data_Computations_ColumnMethod_1.md)The column builder where values should be added

            to.rowCountType:SystemInt32The number of rows which should be added

            to the column builder.argumentsType:System.Collections.GenericIList[IDataColumn](T_Spotfire_Dxp_Data_IDataColumn.md)The input argument columns.
## Remarks

---
The implementor has to add exactlyrowCountitems to

            the column builder.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ColumnMethodT Class](T_Spotfire_Dxp_Data_Computations_ColumnMethod_1.md)[Spotfire.Dxp.Data.Computations Namespace](N_Spotfire_Dxp_Data_Computations.md)