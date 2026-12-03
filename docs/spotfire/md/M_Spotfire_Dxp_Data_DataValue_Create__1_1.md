# DataValueCreateT Method (T)

| DataValueCreateT Method (T) | Spotfire 15.1 API Reference |
| --- | --- |
Creates a DataValue instance of a given runtime type and with a provided initial value.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static DataValue<T> Create<T>( T initialValue )
```

##### Parameters
initialValueType:TThe initial value. If null, then IsNullValue will be true.
##### Type Parameters
TThe generic type, which must match the data type.
##### Return Value
Type:[DataValue](T_Spotfire_Dxp_Data_DataValue_1.md)TA new DataValue instance.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataValue Class](T_Spotfire_Dxp_Data_DataValue.md)Create Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)