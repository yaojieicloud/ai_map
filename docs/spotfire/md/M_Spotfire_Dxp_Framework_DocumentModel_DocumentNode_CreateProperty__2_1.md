# DocumentNodeCreatePropertyTKey, TValue Method (PropertyName, UndoableDictionaryTKey, TValue)

| DocumentNodeCreatePropertyTKey, TValue Method (PropertyName, UndoableDictionaryTKey, TValue) | Spotfire 15.1 API Reference |
| --- | --- |
Creates an[UndoableDictionaryTKey, TValue](T_Spotfire_Dxp_Framework_DocumentModel_UndoableDictionary_2.md)and assigns it to the specifiedfield.

            The[UndoableDictionaryTKey, TValue](T_Spotfire_Dxp_Framework_DocumentModel_UndoableDictionary_2.md)will have the specifiedpropertyName.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DocumentNode Class](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)CreateProperty Overload[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)