# AggregationMethodCreateAccumulatorCore Method

| AggregationMethodCreateAccumulatorCore Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Create an accumulator. A unique instance of the[IAccumulator](T_Spotfire_Dxp_Data_Computations_IAccumulator.md)class should be returned for

            each call.Namespace:[Spotfire.Dxp.Data.Computations](N_Spotfire_Dxp_Data_Computations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[AggregationMethod Class](T_Spotfire_Dxp_Data_Computations_AggregationMethod.md)[Spotfire.Dxp.Data.Computations Namespace](N_Spotfire_Dxp_Data_Computations.md)