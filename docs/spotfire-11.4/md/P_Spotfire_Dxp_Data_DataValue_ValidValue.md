# DataValueValidValue Property

| DataValueValidValue Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets the runtime value contained in this DataValue instance, as a boxed value.

            The getter returns null for reference types and default(T) for value types, if the HasValidValue is false.

            After setting a valid value HasValidValue will be true, HasDataError and IsNullValue will be false,

            and DataError will return null.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public Object ValidValue { get; set; }
```

##### Property Value
Type:Object
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | If the setter is invoked with a null argument. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataValue Class](T_Spotfire_Dxp_Data_DataValue.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)