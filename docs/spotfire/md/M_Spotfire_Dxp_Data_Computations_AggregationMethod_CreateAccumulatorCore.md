# AggregationMethodCreateAccumulatorCore Method

| AggregationMethodCreateAccumulatorCore Method | Spotfire 15.1 API Reference |
| --- | --- |
Create an accumulator. A unique instance of the[IAccumulator](T_Spotfire_Dxp_Data_Computations_IAccumulator.md)class should be returned for

            each call.Namespace:[Spotfire.Dxp.Data.Computations](N_Spotfire_Dxp_Data_Computations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected abstract IAccumulator CreateAccumulatorCore( IDataColumn[] arguments )
```

##### Parameters
argumentsType:[Spotfire.Dxp.DataIDataColumn](T_Spotfire_Dxp_Data_IDataColumn.md)The arguments for the aggregation method. Each argument is specified as a[IDataColumn](T_Spotfire_Dxp_Data_IDataColumn.md), 

            from which for example data type and comparer may be retrieved.
##### Return Value
Type:[IAccumulator](T_Spotfire_Dxp_Data_Computations_IAccumulator.md)
## Remarks

---
Do not read any numerical values from the argument columns they may not be valid in the current context, only

            metadata such as formatter, comparer or data type.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[AggregationMethod Class](T_Spotfire_Dxp_Data_Computations_AggregationMethod.md)[Spotfire.Dxp.Data.Computations Namespace](N_Spotfire_Dxp_Data_Computations.md)