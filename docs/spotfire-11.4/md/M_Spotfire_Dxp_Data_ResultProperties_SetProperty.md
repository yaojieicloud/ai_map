# ResultPropertiesSetProperty Method

| ResultPropertiesSetProperty Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Sets the value of a named property.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public void SetProperty( string name, Object value )
```

##### Parameters
nameType:SystemStringThe property name.valueType:SystemObjectThe property value.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | When the collection is read-only. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ResultProperties Class](T_Spotfire_Dxp_Data_ResultProperties.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)