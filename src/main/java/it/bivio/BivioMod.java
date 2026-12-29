package it.bivio;

import net.fabricmc.api.ModInitializer;
import net.fabricmc.fabric.api.object.builder.v1.entity.FabricDefaultAttributeRegistry;
import net.minecraft.core.Registry;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.core.registries.Registries;
import net.minecraft.resources.Identifier;
import net.minecraft.resources.ResourceKey;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.MobCategory;

/** La storia è tutta in data/bivio/function: qui c'è solo ciò che richiede Java. */
public class BivioMod implements ModInitializer {
    public static EntityType<SentinellaEntity> SENTINELLA;

    public static Identifier id(String path) {
        return Identifier.fromNamespaceAndPath("bivio", path);
    }

    @Override
    public void onInitialize() {
        ResourceKey<EntityType<?>> key = ResourceKey.create(Registries.ENTITY_TYPE, id("sentinella"));
        SENTINELLA = Registry.register(BuiltInRegistries.ENTITY_TYPE, id("sentinella"),
                EntityType.Builder.of(SentinellaEntity::new, MobCategory.CREATURE).sized(0.7f, 2.2f).build(key));
        FabricDefaultAttributeRegistry.register(SENTINELLA, SentinellaEntity.attributi());
    }
}
