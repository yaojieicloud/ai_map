# AddInPersistenceManagerRegistrarAddFieldTypeBinding Method

| AddInPersistenceManagerRegistrarAddFieldTypeBinding Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Adds a binding for the specifiedfieldNamein the class or struct specified bydefiningType.

            The value of such fields are deserialized as the specifiedfieldType.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[AddInPersistenceManagerRegistrar Class](T_Spotfire_Dxp_Application_Extension_AddIn_PersistenceManagerRegistrar.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)