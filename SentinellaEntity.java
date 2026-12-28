package it.bivio;

import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.EquipmentSlot;
import net.minecraft.world.entity.Mob;
import net.minecraft.world.entity.PathfinderMob;
import net.minecraft.world.entity.ai.attributes.AttributeSupplier;
import net.minecraft.world.entity.ai.attributes.Attributes;
import net.minecraft.world.entity.ai.goal.*;
import net.minecraft.world.entity.ai.goal.target.HurtByTargetGoal;
import net.minecraft.world.entity.ai.goal.target.NearestAttackableTargetGoal;
import net.minecraft.world.entity.monster.Monster;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.level.Level;

/** Guardiano del tempo: combatte i mostri e chi porta la maschera del tiranno. */
public class SentinellaEntity extends PathfinderMob {
    public SentinellaEntity(EntityType<? extends SentinellaEntity> type, Level level) {
        super(type, level);
    }

    public static AttributeSupplier.Builder attributi() {
        return Mob.createMobAttributes()
                .add(Attributes.MAX_HEALTH, 80).add(Attributes.MOVEMENT_SPEED, 0.3)
                .add(Attributes.ATTACK_DAMAGE, 9).add(Attributes.FOLLOW_RANGE, 32);
    }

    @Override
    protected void registerGoals() {
        goalSelector.addGoal(0, new FloatGoal(this));
        goalSelector.addGoal(1, new MeleeAttackGoal(this, 1.0, true));
        goalSelector.addGoal(5, new WaterAvoidingRandomStrollGoal(this, 0.7));
        goalSelector.addGoal(6, new LookAtPlayerGoal(this, Player.class, 8f));
        targetSelector.addGoal(1, new HurtByTargetGoal(this));
        targetSelector.addGoal(2, new NearestAttackableTargetGoal<>(this, Player.class, 10, true, false,
                (bersaglio, level) -> BuiltInRegistries.ITEM
                        .getKey(bersaglio.getItemBySlot(EquipmentSlot.HEAD).getItem())
                        .toString().equals("infinitystones:doom_mask")));
        targetSelector.addGoal(3, new NearestAttackableTargetGoal<>(this, Monster.class, true));
    }
}
