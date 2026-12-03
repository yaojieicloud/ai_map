# DataPropertyCreateCustomPrototype Method (String, String, Object, DataType, DataPropertyAttributes)

| DataPropertyCreateCustomPrototype Method (String, String, Object, DataType, DataPropertyAttributes) | Spotfire 15.1 API Reference |
| --- | --- |
Creates a prototype for a custom data property.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataProperty Class](T_Spotfire_Dxp_Data_DataProperty.md)CreateCustomPrototype Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)