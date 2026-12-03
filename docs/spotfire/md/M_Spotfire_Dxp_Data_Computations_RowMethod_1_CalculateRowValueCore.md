# RowMethodTCalculateRowValueCore Method

| RowMethodTCalculateRowValueCore Method | Spotfire 15.1 API Reference |
| --- | --- |
Calculates the value for a row. The method should modify theresult[DataValue](T_Spotfire_Dxp_Data_DataValue.md)with the result of the calculation.Namespace:[Spotfire.Dxp.Data.Computations](N_Spotfire_Dxp_Data_Computations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected abstract void CalculateRowValueCore( DataValue[] arguments, DataValue<T> result )
```

##### Parameters
argumentsType:[Spotfire.Dxp.DataDataValue](T_Spotfire_Dxp_Data_DataValue.md)The arguments.resultType:[Spotfire.Dxp.DataDataValue](T_Spotfire_Dxp_Data_DataValue_1.md)[T](T_Spotfire_Dxp_Data_Computations_RowMethod_1.md)The result, the method should set the value of this parameter to the result.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[RowMethodT Class](T_Spotfire_Dxp_Data_Computations_RowMethod_1.md)[Spotfire.Dxp.Data.Computations Namespace](N_Spotfire_Dxp_Data_Computations.md)