# ColumnMethodTCalculateColumnCore Method

| ColumnMethodTCalculateColumnCore Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Calculates the column from the input column arguments by adding

            the row values to the column builder.Namespace:[Spotfire.Dxp.Data.Computations](N_Spotfire_Dxp_Data_Computations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ColumnMethodT Class](T_Spotfire_Dxp_Data_Computations_ColumnMethod_1.md)[Spotfire.Dxp.Data.Computations Namespace](N_Spotfire_Dxp_Data_Computations.md)