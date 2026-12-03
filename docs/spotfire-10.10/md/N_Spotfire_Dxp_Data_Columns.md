# Spotfire.Dxp.Data.Columns Namespace

| Spotfire.Dxp.Data.Columns Namespace | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
TheSpotfire.Dxp.Data.Columnsnamespace contains classes for dynamically generating data columns.
## Classes

---

|   | Class | Description |
| --- | --- | --- |
|   | [ColumnBuilder](T_Spotfire_Dxp_Data_Columns_ColumnBuilder.md) | See the documentation for the generic ColumnBuilderT class. This class cannot be used directly. |
|   | [ColumnBuilderT](T_Spotfire_Dxp_Data_Columns_ColumnBuilder_1.md) | This class is used to dynamically create a column. This class cannot be instantiated directly. It is given as an argument to the calculation method for classes inheriting from the Spotfire.Dxp.Application.Extension.CustomColumnMethod<T> class. Classes inheriting from the Spotfire.Dxp.Application.Extension.CustomCalculation<TSettings, TResults> class can also retrieve instances of this class by using the Spotfire.Dxp.Application.Extension.CustomCalculation<TSettings, TResults>.GetColumnBuilder<TDataValue> method. |
