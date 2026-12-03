# DataValuePropertiesGetPropertyValue Method

| DataValuePropertiesGetPropertyValue Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the value of a named property.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataValueProperties Class](T_Spotfire_Dxp_Data_DataValueProperties.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)