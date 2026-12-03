# DataValuePropertiesGetPropertyValue Method

| DataValuePropertiesGetPropertyValue Method | Spotfire 15.1 API Reference |
| --- | --- |
Gets the value of a named property.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public Object GetPropertyValue( string propertyName )
```

##### Parameters
propertyNameType:SystemStringThe name of the property.
##### Return Value
Type:ObjectThe property value.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | IfpropertyNameis not the name of a property. |

## Remarks

---
Use HasPropertyValue to check if a property name exists,

            before calling this function.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataValueProperties Class](T_Spotfire_Dxp_Data_DataValueProperties.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)