# DataValueTValidValue Property

| DataValueTValidValue Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets the valid value contained in this DataValue instance.

            A default value is returned if there is no valid value.

            After setting a valid value HasValidValue will be true, HasDataError and IsNullValue will be false,

            and DataError will return null.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public T ValidValue { get; set; }
```

##### Property Value
Type:[T](T_Spotfire_Dxp_Data_DataValue_1.md)
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | If the setter is invoked with a null argument (for a value of a reference type). |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataValueT Class](T_Spotfire_Dxp_Data_DataValue_1.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)