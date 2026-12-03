# RowMethodTCalculateRowValueCore Method

| RowMethodTCalculateRowValueCore Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Calculates the value for a row. The method should modify theresult[DataValue](T_Spotfire_Dxp_Data_DataValue.md)with the result of the calculation.Namespace:[Spotfire.Dxp.Data.Computations](N_Spotfire_Dxp_Data_Computations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[RowMethodT Class](T_Spotfire_Dxp_Data_Computations_RowMethod_1.md)[Spotfire.Dxp.Data.Computations Namespace](N_Spotfire_Dxp_Data_Computations.md)