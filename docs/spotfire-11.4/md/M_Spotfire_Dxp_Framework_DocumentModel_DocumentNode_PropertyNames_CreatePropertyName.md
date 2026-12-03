# DocumentNodePropertyNamesCreatePropertyName Method

| DocumentNodePropertyNamesCreatePropertyName Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Creates a new instance of the[PropertyName](T_Spotfire_Dxp_Framework_DocumentModel_PropertyName.md)class.

            NOTE: This method shall only be called to initialize static readonly members in classes

            that derive from the[DocumentNodePropertyNames](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_PropertyNames.md)class.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
protected static PropertyName CreatePropertyName( string name )
```

##### Parameters
nameType:SystemStringThe name of the underlying property that is represented by this class. 

            To guarantee that serialzation always works it is crucial that this name 

            is the same as the name of the underlying property.
##### Return Value
Type:[PropertyName](T_Spotfire_Dxp_Framework_DocumentModel_PropertyName.md)
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DocumentNodePropertyNames Class](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_PropertyNames.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)