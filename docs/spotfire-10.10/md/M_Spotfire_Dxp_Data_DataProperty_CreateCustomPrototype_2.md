# DataPropertyCreateCustomPrototype Method (String, String, Object, DataType, DataPropertyAttributes)

| DataPropertyCreateCustomPrototype Method (String, String, Object, DataType, DataPropertyAttributes) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Creates a prototype for a custom data property.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public static DataProperty CreateCustomPrototype( string propertyName, string description, Object defaultValue, DataType dataType, DataPropertyAttributes attributes )
```

##### Parameters
propertyNameType:SystemStringThe property name, must be a qualified name.descriptionType:SystemStringThe description of the property.defaultValueType:SystemObjectThe default value.dataTypeType:[Spotfire.Dxp.DataDataType](T_Spotfire_Dxp_Data_DataType.md)The value type.attributesType:[Spotfire.Dxp.DataDataPropertyAttributes](T_Spotfire_Dxp_Data_DataPropertyAttributes.md)The property attributes.
##### Return Value
Type:[DataProperty](T_Spotfire_Dxp_Data_DataProperty.md)A data property prototype.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataProperty Class](T_Spotfire_Dxp_Data_DataProperty.md)CreateCustomPrototype Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)