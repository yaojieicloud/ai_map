# DocumentNodeCreatePropertyTKey, TValue Method (PropertyName, UndoableDictionaryTKey, TValue)

| DocumentNodeCreatePropertyTKey, TValue Method (PropertyName, UndoableDictionaryTKey, TValue) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Creates an[UndoableDictionaryTKey, TValue](T_Spotfire_Dxp_Framework_DocumentModel_UndoableDictionary_2.md)and assigns it to the specifiedfield.

            The[UndoableDictionaryTKey, TValue](T_Spotfire_Dxp_Framework_DocumentModel_UndoableDictionary_2.md)will have the specifiedpropertyName.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
protected void CreateProperty<TKey, TValue>( PropertyName propertyName, out UndoableDictionary<TKey, TValue> field )
```

##### Parameters
propertyNameType:[Spotfire.Dxp.Framework.DocumentModelPropertyName](T_Spotfire_Dxp_Framework_DocumentModel_PropertyName.md)The[PropertyName](T_Spotfire_Dxp_Framework_DocumentModel_PropertyName.md)used by the[UndoableDictionaryTKey, TValue](T_Spotfire_Dxp_Framework_DocumentModel_UndoableDictionary_2.md).fieldType:[Spotfire.Dxp.Framework.DocumentModelUndoableDictionary](T_Spotfire_Dxp_Framework_DocumentModel_UndoableDictionary_2.md)TKey,TValueThe field that the[UndoableDictionaryTKey, TValue](T_Spotfire_Dxp_Framework_DocumentModel_UndoableDictionary_2.md)will be assigned to. This shall be areadonlyfield.
##### Type Parameters
TKeyThe type of the keyes used by the[UndoableDictionaryTKey, TValue](T_Spotfire_Dxp_Framework_DocumentModel_UndoableDictionary_2.md).

            This type must implementIComparableTand may not derive from[DocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md).TValueThe type of the values held by the[UndoableDictionaryTKey, TValue](T_Spotfire_Dxp_Framework_DocumentModel_UndoableDictionary_2.md).
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DocumentNode Class](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)CreateProperty Overload[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)