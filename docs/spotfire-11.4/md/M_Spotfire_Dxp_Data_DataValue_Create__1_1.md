# DataValueCreateT Method (T)

| DataValueCreateT Method (T) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Creates a DataValue instance of a given runtime type and with a provided initial value.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataValue Class](T_Spotfire_Dxp_Data_DataValue.md)Create Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)