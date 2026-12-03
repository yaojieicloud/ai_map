# DocumentNodeCreateEventRelay Method (PropertyName, StatelessDependencyDeclarer, EventRelayMode)

| DocumentNodeCreateEventRelay Method (PropertyName, StatelessDependencyDeclarer, EventRelayMode) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Creates an event relay. An event relay is a property in the document model

            which propagates event.

            An event is raised for the event relay whenever when the trigger returned by the

            specifieddependencyDeclarerfires.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
protected void CreateEventRelay( PropertyName propertyName, StatelessDependencyDeclarer dependencyDeclarer, EventRelayMode eventRelayMode )
```

##### Parameters
propertyNameType:[Spotfire.Dxp.Framework.DocumentModelPropertyName](T_Spotfire_Dxp_Framework_DocumentModel_PropertyName.md)The name of the property.dependencyDeclarerType:[Spotfire.Dxp.Framework.DocumentModelStatelessDependencyDeclarer](T_Spotfire_Dxp_Framework_DocumentModel_StatelessDependencyDeclarer.md)A delegate that declares the properties that the created event relay depends on.eventRelayModeType:[Spotfire.Dxp.Framework.DocumentModelEventRelayMode](T_Spotfire_Dxp_Framework_DocumentModel_EventRelayMode.md)The event relay mode.
## Remarks

---
Note that there is a performance penalty with passing in[PropagateEventsInAffectedViews](T_Spotfire_Dxp_Framework_DocumentModel_EventRelayMode.md)foreventRelayMode.

            Thus you should use[DoNotPropagateViewEvents](T_Spotfire_Dxp_Framework_DocumentModel_EventRelayMode.md)unless the event relay needs to propagate events from view properties.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DocumentNode Class](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)CreateEventRelay Overload[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)