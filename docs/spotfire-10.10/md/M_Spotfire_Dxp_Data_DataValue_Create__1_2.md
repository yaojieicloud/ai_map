# DataValueCreateT Method (T, Boolean)

| DataValueCreateT Method (T, Boolean) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Creates a DataValue instance of a given runtime type and with a provided initial value.

            This method is redundant but useful in practice.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public static DataValue<T> Create<T>( T initialValue, bool isValid )
```

##### Parameters
initialValueType:TThe initial value. If null, then IsNullValue will be true.isValidType:SystemBooleanIf true, the initial value is valid. If false, the initial value should

            not be used, and IsNullValue will be set to true.
##### Type Parameters
TThe generic type, which must match the data type.
##### Return Value
Type:[DataValue](T_Spotfire_Dxp_Data_DataValue_1.md)TA new DataValue instance.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | If isValid is true and initialValue is null, which is contradictory information. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataValue Class](T_Spotfire_Dxp_Data_DataValue.md)Create Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)