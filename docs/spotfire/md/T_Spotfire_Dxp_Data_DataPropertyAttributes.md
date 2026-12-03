# DataPropertyAttributes Enumeration

| DataPropertyAttributes Enumeration | Spotfire 15.1 API Reference |
| --- | --- |
Attributes for a[DataProperty](T_Spotfire_Dxp_Data_DataProperty.md). 
            Custom data properties should almost always use[DefaultAttributes](P_Spotfire_Dxp_Data_DataProperty_DefaultAttributes.md).Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [FlagsAttribute] [PersistenceVersionAttribute(2, 0)] public enum DataPropertyAttributes
```

## Members

---

|   | Member name | Value | Description |
| --- | --- | --- | --- |
|   | None | 0 | The empty set of attributes. |
|   | IsStandard | 1 | True if the data property is built-in. |
|   | IsPersistent | 2 | True if the property shall be included in the analysis file. |
|   | IsVisible | 4 | True if the property is displayed in the data properties UI, but false is the property requires a special editor. |
|   | IsEditable | 8 | True if the property value can be edited by the user, but false if the property requires a special editor. |
|   | IsListValued | 16 | True if the property takes multiple values (the value is an array). |
|   | IsCalculated | 32 | True if the property value is calculated or derived from the context. |
|   | IsPropagated | 64 | True if the property shall be copied to objects derived from the container. For example, a column property that is propagated to a derived data view. |
|   | HasInheritedType | 128 | True if the property has a value type that is derived from the container. For example, a column property that is a list of column values. |
|   | IsSearchable | 256 | True if the property can be used in search expressions. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)