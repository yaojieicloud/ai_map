# AddInPersistenceManagerRegistrarAddFieldTypeBinding Method

| AddInPersistenceManagerRegistrarAddFieldTypeBinding Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Adds a binding for the specifiedfieldNamein the class or struct specified bydefiningType.

            The value of such fields are deserialized as the specifiedfieldType.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public void AddFieldTypeBinding( Type definingType, string fieldName, Type fieldType )
```

##### Parameters
definingTypeType:SystemTypeType of the class or struct that defines the field.fieldNameType:SystemStringName of the field in thedefiningType.fieldTypeType:SystemTypeThe Type that the value of the field shall deserialize as.
## Remarks

---
Use this class to add support for backwards compatibility with respect to type changes of

            fields in a class or struct. Note that the new type of the field 

            (specified byfieldType) must be able to deserialize itself from 

            the serialized info stored by the old type of the field.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[AddInPersistenceManagerRegistrar Class](T_Spotfire_Dxp_Application_Extension_AddIn_PersistenceManagerRegistrar.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)