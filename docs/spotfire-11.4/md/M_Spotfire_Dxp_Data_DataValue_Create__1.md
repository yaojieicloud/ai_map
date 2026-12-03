# DataValueCreateT Method

| DataValueCreateT Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Creates a DataValue instance of a given runtime type.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public static DataValue<T> Create<T>()
```

##### Type Parameters
TThe generic type, which must match a known data type.
##### Return Value
Type:[DataValue](T_Spotfire_Dxp_Data_DataValue_1.md)TA new DataValue instance of the given type, initially set to a null value.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | If the generic type does not match a data type. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataValue Class](T_Spotfire_Dxp_Data_DataValue.md)Create Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)